import { test } from "node:test";
import assert from "node:assert/strict";
import { weekOn, weekLabel } from "../src/utils/dates.ts";

test("inclusive week lookup handles Sunday, Monday, and an unverified gap", () => {
  const weeks = [
    { start: "2026-11-23", end: "2026-11-29" },
    { start: "2026-11-30", end: "2026-12-06" },
  ];
  assert.equal(weekOn(weeks, "2026-11-29"), weeks[0]);
  assert.equal(weekOn(weeks, "2026-11-30"), weeks[1]);
  assert.equal(weekOn(weeks, "2026-12-07"), undefined);
});
test("date labels distinguish years and cross-month boundaries", () => {
  assert.equal(
    weekLabel("2026-12-28", "2027-01-03"),
    "Dec 28, 2026–Jan 3, 2027",
  );
  assert.equal(weekLabel("2026-11-23", "2026-11-29"), "Nov 23–29, 2026");
});
