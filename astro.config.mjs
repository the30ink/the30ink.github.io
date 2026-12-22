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
      pagination: false,
      customCss: [
        '@fontsource/noto-serif-sc/600.css',
        '@fontsource-variable/newsreader/standard.css',
        '@fontsource-variable/newsreader/standard-italic.css',
        './src/styles/custom.css',
      ],
      routeMiddleware: './src/routeData.ts',
      components: {
        Header: './src/components/Header.astro',
        PageTitle: './src/components/PageTitle.astro',
        PageSidebar: './src/components/PageSidebar.astro',
        TwoColumnContent: './src/components/TwoColumnContent.astro',
        Footer: './src/components/Footer.astro',
      },
    }),
  ],
});
