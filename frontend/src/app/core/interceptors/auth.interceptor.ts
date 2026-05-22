import { HttpErrorResponse, HttpInterceptorFn } from '@angular/common/http';
import { inject } from '@angular/core';
import { Router } from '@angular/router';
import { catchError, throwError } from 'rxjs';

import { AuthService } from '../auth/auth.service';

export const authInterceptor: HttpInterceptorFn = (request, next) => {
  const router = inject(Router);
  const auth = inject(AuthService);
  const credentialedRequest = request.clone({ withCredentials: true });

  return next(credentialedRequest).pipe(
    catchError((error: unknown) => {
      if (error instanceof HttpErrorResponse && error.status === 401) {
        auth.clearSession();
        if (!request.url.includes('/auth/login')) {
          void router.navigate(['/login']);
        }
      }

      if (error instanceof HttpErrorResponse && error.status === 403) {
        return throwError(() => error);
      }

      return throwError(() => error);
    }),
  );
};
