"""Regression checks for the email approval boundary and crash-safe content publication."""

import json
import tempfile
import unittest
from datetime import date
from email.message import EmailMessage
from pathlib import Path
from unittest.mock import patch

from packet import fingerprint, put
from weekly import monday_for, process, reply_text

CFG = {"reviewer": "reader@example.org", "sender": "editor@example.net"}
THREAD = {"thread": "current", "rfc_id": "<proof@example.net>"}


def incoming(
    body,
    sender=CFG["reviewer"],
    ref=THREAD["rfc_id"],
    auth="dmarc=pass header.from=example.org",
):
    msg = EmailMessage()
    msg["From"] = sender
    msg["In-Reply-To"] = ref
    msg["Authentication-Results"] = "mx.google.com; " + auth
    msg.set_content(body)
    return msg


class ApprovalTests(unittest.TestCase):
    def text(self, body, **kwargs):
        return reply_text(
            incoming(body, **kwargs), {"thread_id": "current"}, THREAD, CFG
        )

    def test_approved_with_quoted_email(self):
        self.assertEqual(
            self.text(
                "Approved\n\nOn Sun, Editor wrote:\n\n> Review these\n> five slides"
            ),
            "Approved",
        )

    def test_html_only_reply_with_quoted_history(self):
        msg = incoming("")
        msg.set_content(
            "<div>Approved</div><blockquote><p>Old review</p></blockquote>",
            subtype="html",
        )
        self.assertEqual(
            reply_text(msg, {"thread_id": "current"}, THREAD, CFG), "Approved"
        )
        msg.set_content(
            "<blockquote>Approved</blockquote><p>Change slide 4</p>", subtype="html"
        )
        self.assertEqual(
            reply_text(msg, {"thread_id": "current"}, THREAD, CFG), "Change slide 4"
        )

    def test_conditional_and_bottom_posted_feedback(self):
        for body in [
            "Approved, but change slide 3",
            "Approved\n> An earlier note\nPlease fix the title",
        ]:
            self.assertIn(" ", self.text(body))
        self.assertIsNone(self.text("> Approved"))

    def test_wrong_sender_stale_version_and_unauthenticated_mail(self):
        for changes in [
            {"sender": "other@example.org"},
            {"ref": "<older>"},
            {"auth": "dmarc=fail header.from=example.org"},
        ]:
            self.assertIsNone(self.text("Approved", **changes))
        self.assertIsNone(
            reply_text(incoming("Approved"), {"thread_id": "old"}, THREAD, CFG)
        )

    def test_retry_cannot_publish_without_approval(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            state = {**THREAD, "folder": "v1", "status": "review", "subject": "packet"}
            with (
                patch("weekly.search_ids", return_value=[]),
                patch("weekly.publish") as publish,
            ):
                process(None, base, state, CFG)
                publish.assert_not_called()

    def test_authenticated_request_drives_revision_and_new_review(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp) / "2026-11-30"
            put(base / "v1" / "outline.json", {})
            state = {
                **THREAD,
                "folder": "v1",
                "status": "review",
                "subject": "packet",
                "version": 1,
            }
            with (
                patch("weekly.search_ids", return_value=["reply"]),
                patch(
                    "weekly.message",
                    return_value=(incoming("Change slide 2"), {"thread_id": "current"}),
                ),
                patch("weekly.generate", return_value={}) as generate,
                patch(
                    "weekly.new_version",
                    return_value={"version": 2, "status": "prepared"},
                ),
                patch("weekly.deliver") as deliver,
                patch("weekly.publish") as publish,
            ):
                process(None, base, state, CFG)
                self.assertEqual(generate.call_args.args[-1], "Change slide 2")
                self.assertEqual(deliver.call_args.args[2]["version"], 2)
                publish.assert_not_called()

    def test_approved_packet_hits_publication_then_verifies_site(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp) / "2026-11-30"
            path = base / "v1"
            path.mkdir(parents=True)
            for i in range(1, 6):
                (path / f"study-{i}.svg").write_bytes(b"reviewed")
            state = {**THREAD, "folder": "v1", "status": "review", "subject": "packet"}
            with (
                patch("weekly.search_ids", return_value=["reply"]),
                patch(
                    "weekly.message",
                    return_value=(incoming("APPROVED!"), {"thread_id": "current"}),
                ),
                patch("weekly.publish", return_value="approved-commit") as publish,
                patch("weekly.urlopen") as url,
            ):
                url.return_value.__enter__.return_value.read.return_value = b"reviewed"
                process(None, base, state, {**CFG, "site": "https://example.net"})
                self.assertEqual(publish.call_count, 1)
                self.assertEqual(
                    json.loads((base / "state.json").read_text())["status"], "published"
                )


class PacketTests(unittest.TestCase):
    def test_year_boundary_and_catchup(self):
        self.assertEqual(monday_for(date(2028, 12, 31)), date(2029, 1, 1))
        self.assertEqual(monday_for(date(2029, 1, 1)), date(2029, 1, 1))

    def test_change_invalidates_manifest(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp)
            put(path / "outline.json", {})
            before = fingerprint(path)
            (path / "study-1.png").write_bytes(b"changed")
            self.assertNotEqual(before, fingerprint(path))


if __name__ == "__main__":
    unittest.main()
