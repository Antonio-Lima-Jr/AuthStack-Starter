import { Routes } from '@angular/router';

// Feature routes should be lazy-loaded from modules/*.
// Auth flows must call the backend API, never Keycloak directly.
export const routes: Routes = [
  {
    path: 'login',
    loadComponent: () =>
      import('./modules/login/login').then((module) => module.Login),
  },
  {
    path: '',
    loadComponent: () =>
      import('./modules/dashboard/dashboard').then((module) => module.Dashboard),
    pathMatch: 'full',
  },
  {
    path: '**',
    redirectTo: '',
  },
];
