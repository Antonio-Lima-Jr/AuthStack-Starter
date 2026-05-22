import { ApplicationConfig, provideBrowserGlobalErrorListeners } from '@angular/core';
import { provideHttpClient, withInterceptors } from '@angular/common/http';
import { provideRouter } from '@angular/router';

import { apiInterceptor } from './core/interceptors/api.interceptor';
import { routes } from './app.routes';

// Global providers must keep auth and API integration backend-owned.
// The frontend calls FastAPI; it must not integrate directly with Keycloak.
export const appConfig: ApplicationConfig = {
  providers: [
    provideBrowserGlobalErrorListeners(),
    provideRouter(routes),
    provideHttpClient(withInterceptors([apiInterceptor])),
  ]
};
