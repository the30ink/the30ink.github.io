import { getCollection, type CollectionEntry } from 'astro:content';

export const sections = [
  { dir: 'tech', name: '技术', desc: '值得反复读的技术文章，和读完之后的整理' },
  { dir: 'papers', name: '论文', desc: '解决什么问题、怎么做的、对我有什么用' },
  { dir: 'practice', name: '实践', desc: '动手做过的事情，结果和踩过的坑' },
  { dir: 'reposts', name: '转载', desc: '别人写的好文章，附原文链接' },
  { dir: 'poteto', name: '土豆姐', desc: 'Lauren Tan 的演讲、播客和访谈，每期一篇深度总结' },
];

export type Post = CollectionEntry<'docs'>;

export const sectionOf = (id: string) => sections.find((s) => id.startsWith(`${s.dir}/`));
export const isoDate = (d: Date) => d.toISOString().slice(0, 10);

/** Dated, published articles, newest first; one section's when `dir` is given. */
export async function getPosts(dir?: string): Promise<Post[]> {
  const posts = await getCollection(
    'docs',
    (e) => e.data.date && !e.data.draft && (dir ? e.id.startsWith(`${dir}/`) : sectionOf(e.id)),
  );
  return posts.sort((a, b) => b.data.date!.getTime() - a.data.date!.getTime());
}
