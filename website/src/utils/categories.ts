export const categories = {
  "come-follow-me": [
    "Come, Follow Me",
    "Weekly readings and visual companions for home and classroom study.",
  ],
  "jesus-christ": [
    "Jesus Christ",
    "Explore the life, ministry, and teachings of the Savior.",
  ],
  scriptures: [
    "Scriptures",
    "Read familiar passages through their structure, setting, and connections.",
  ],
  "general-conference": [
    "General Conference",
    "Study invitations, references, and themes in conference addresses.",
  ],
  "prophets-and-apostles": [
    "Prophets and Apostles",
    "Explore the lives and teachings of prophetic witnesses.",
  ],
  "church-history": [
    "Church History",
    "Discover the places, people, and records of the Restoration.",
  ],
  temples: ["Temples", "Explore sacred worship across time and place."],
  "gospel-principles": [
    "Gospel Principles",
    "Study principles of the gospel through connected passages.",
  ],
  christmas: [
    "Christmas",
    "Prophecies and accounts of the birth of Jesus Christ.",
  ],
  easter: [
    "Easter",
    "Scriptural accounts of the Atonement and Resurrection of Jesus Christ.",
  ],
  "special-editions": [
    "Special Editions",
    "Thematic studies from the journal.",
  ],
} as const;
export type Category = keyof typeof categories;
export const categoryIds = Object.keys(categories) as [Category, ...Category[]];
export const illustrated = [
  "scriptures",
  "jesus-christ",
  "church-history",
] as const;
