import type { Post } from './sections';

type Talk = NonNullable<Post['data']['talk']>;

export const pad = (n: number) => String(n).padStart(2, '0');

/** Where to watch. */
export const watchLinks = (talk: Talk) => [
  ...(talk.youtube ? [{ name: 'YouTube', url: `https://www.youtube.com/watch?v=${talk.youtube}` }] : []),
  ...(talk.x ? [{ name: 'X', url: talk.x }] : []),
];
