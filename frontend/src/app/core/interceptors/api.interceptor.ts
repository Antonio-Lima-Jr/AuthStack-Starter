import { HttpInterceptorFn } from '@angular/common/http';
import { catchError, throwError } from 'rxjs';

export const apiInterceptor: HttpInterceptorFn = (request, next) => {
  const credentialedRequest = request.clone({
    withCredentials: true,
  });

  return next(credentialedRequest).pipe(
    catchError((error: unknown) => {
      return throwError(() => error);
    }),
  );
};
