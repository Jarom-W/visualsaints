export function localDay(date = new Date()) {
  return [
    date.getFullYear(),
    String(date.getMonth() + 1).padStart(2, "0"),
    String(date.getDate()).padStart(2, "0"),
  ].join("-");
}

export function formatDay(
  day: string,
  options: Intl.DateTimeFormatOptions = {
    month: "long",
    day: "numeric",
    year: "numeric",
  },
) {
  return new Intl.DateTimeFormat("en-US", {
    ...options,
    timeZone: "UTC",
  }).format(new Date(day + "T12:00:00Z"));
}

export function weekLabel(start: string, end: string) {
  const first = formatDay(start, {
    month: "short",
    day: "numeric",
    ...(start.slice(0, 4) !== end.slice(0, 4) && { year: "numeric" }),
  });
  const last =
    start.slice(0, 7) === end.slice(0, 7)
      ? String(Number(end.slice(8)))
      : formatDay(end, { month: "short", day: "numeric" });
  return first + "–" + last + ", " + end.slice(0, 4);
}

/** ISO calendar dates sort chronologically without converting a lesson to a time zone. */
export function weekOn<T extends { start: string; end: string }>(
  weeks: T[],
  day: string,
) {
  return weeks.find((week) => week.start <= day && day <= week.end);
}
