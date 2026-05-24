import {
  ApplicationConfig,
  inject,
  provideAppInitializer,
  provideBrowserGlobalErrorListeners,
} from '@angular/core';
import { provideHttpClient, withInterceptors } from '@angular/common/http';
import { provideRouter } from '@angular/router';
import { firstValueFrom } from 'rxjs';

import { AuthService } from './core/auth/auth.service';
import { authInterceptor } from './core/interceptors/auth.interceptor';
import { routes } from './app.routes';

function initializeAuthSession(): Promise<boolean> {
  return firstValueFrom(inject(AuthService).loadSession());
}

// Global providers must keep auth and API integration backend-owned.
// The frontend calls FastAPI; it must not integrate directly with Keycloak.
export const appConfig: ApplicationConfig = {
  providers: [
    provideBrowserGlobalErrorListeners(),
    provideRouter(routes),
    provideHttpClient(withInterceptors([authInterceptor])),
    provideAppInitializer(initializeAuthSession),
  ],
};
