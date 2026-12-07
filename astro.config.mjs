import { defineConfig } from 'astro/config';

// Le site est servi sous https://phracktale.com/veille/ia/
export default defineConfig({
  site: 'https://phracktale.com',
  base: '/veille/ia',
  trailingSlash: 'always',
  build: { format: 'directory' },
});
