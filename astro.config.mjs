// @ts-check
import { defineConfig } from 'astro/config';
import starlight from '@astrojs/starlight';

export default defineConfig({
  site: 'https://the30ink.github.io',
  integrations: [
    starlight({
      title: 'the30ink',
      description: '读过的、做过的、想过的。',
      defaultLocale: 'root',
      locales: { root: { label: '简体中文', lang: 'zh-CN' } },
      favicon: '/favicon.svg',
      lastUpdated: true,
      social: [{ icon: 'github', label: 'GitHub', href: 'https://github.com/the30ink' }],
      customCss: ['lxgw-wenkai-screen-webfont/lxgwwenkaiscreen.css', './src/styles/custom.css'],
      sidebar: [
        { label: '技术', items: [{ autogenerate: { directory: 'tech' } }] },
        { label: '论文', items: [{ autogenerate: { directory: 'papers' } }] },
        { label: '实践', items: [{ autogenerate: { directory: 'practice' } }] },
        { label: '关于', link: '/about/' },
      ],
    }),
  ],
});
