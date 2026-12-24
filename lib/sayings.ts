export type Saying = { mr: string; en: string };

// The Marathi sayings come from app/proverbs/page.tsx.
export const sayings: Saying[] = [
  { mr: 'अंथरूण पाहून पाय पसरावे', en: 'Look at your bed before you stretch your legs.' },
  { mr: 'उथळ पाण्याला खळखळाट फार', en: 'Shallow water makes the most noise.' },
  { mr: 'अति तिथे माती', en: 'Too much of anything ends in dust.' },
  { mr: 'उतावळा नवरा, गुडघ्याला बाशिंग', en: 'The eager groom ties the crown to his knee.' },
  { mr: 'आग रामेश्वरी, बंब सोमेश्वरी', en: 'The fire is in one town, the fire engine in another.' },
  { mr: 'उडाला तर कावळा, बुडाला तर बेडूक', en: 'If it flies, it is a crow. If it dives, it is a frog.' },
  { mr: 'इकडे आड, तिकडे विहीर', en: 'A pit on this side, a well on that side.' },
  { mr: 'उकराल माती तर पिकतील मोती', en: 'Dig the soil, and pearls will grow.' },
  { mr: 'उखळात डोके घातल्यावर मुसळाची भीती कशाला?', en: 'Your head is in the mortar. Why fear the pestle?' },
  { mr: 'असतील शिते तर जमतील भूते', en: 'Where there is rice, the ghosts gather.' },
];

const DAY = 86_400_000;
const INDIA = 5.5 * 3_600_000;

// One saying for each day. The day starts at midnight in India.
export const sayingIndex = (now: number) => Math.floor((now + INDIA) / DAY) % sayings.length;
