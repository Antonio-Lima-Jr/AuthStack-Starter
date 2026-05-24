import { Routes } from '@angular/router';

import { authGuard } from './core/guards/auth.guard';

// Feature routes should be lazy-loaded from modules/*.
// Auth flows must call the backend API, never Keycloak directly.
export const routes: Routes = [
  {
    path: 'login',
    loadComponent: () => import('./modules/login/login').then((module) => module.Login),
  },
  {
    path: '',
    loadComponent: () => import('./modules/dashboard/dashboard').then((module) => module.Dashboard),
    canActivate: [authGuard],
    pathMatch: 'full',
  },
  {
    path: 'tasks',
    loadComponent: () => import('./modules/tasks/tasks').then((module) => module.Tasks),
    canActivate: [authGuard],
  },
  {
    path: '**',
    redirectTo: '',
  },
];
