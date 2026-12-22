import { defineRouteMiddleware } from '@astrojs/starlight/route-data';

// Navigation lives in the header, so no page shows Starlight's sidebar.
export const onRequest = defineRouteMiddleware((context) => {
  context.locals.starlightRoute.hasSidebar = false;
});
