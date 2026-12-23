import type { Post } from './sections';

type Talk = NonNullable<Post['data']['talk']>;

export const pad = (n: number) => String(n).padStart(2, '0');

/** "1:02:38" or "17:31" in seconds. */
export const seconds = (t: string) => t.split(':').reduce((sum, part) => sum * 60 + Number(part), 0);

/** Where to watch: the original first, then the mirror with Chinese subtitles. */
export const watchLinks = (talk: Talk) => [
  ...(talk.youtube ? [{ name: 'YouTube', url: `https://www.youtube.com/watch?v=${talk.youtube}` }] : []),
  ...(talk.x ? [{ name: 'X', url: talk.x }] : []),
  ...(talk.bilibili
    ? [{ name: `B 站${talk.bilibili.label}`, url: `https://www.bilibili.com/video/${talk.bilibili.id}/` }]
    : []),
];
