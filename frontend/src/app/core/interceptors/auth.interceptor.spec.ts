import { HttpErrorResponse, HttpHandlerFn, HttpRequest, HttpResponse } from '@angular/common/http';
import { TestBed } from '@angular/core/testing';
import { Router } from '@angular/router';
import { of, throwError } from 'rxjs';

import { AuthService } from '../auth/auth.service';
import { authInterceptor } from './auth.interceptor';

describe('authInterceptor', () => {
  const authService = {
    clearSession: vi.fn(),
  };
  const router = {
    navigate: vi.fn(),
  };

  beforeEach(() => {
    authService.clearSession.mockReset();
    router.navigate.mockReset();

    TestBed.configureTestingModule({
      providers: [
        { provide: AuthService, useValue: authService },
        { provide: Router, useValue: router },
      ],
    });
  });

  it('adds credentials to API requests', () => {
    const request = new HttpRequest('GET', '/api/v1/auth/me');
    const forwardedRequests: HttpRequest<unknown>[] = [];
    const next: HttpHandlerFn = (handledRequest) => {
      forwardedRequests.push(handledRequest);
      return of(new HttpResponse({ status: 200 }));
    };

    TestBed.runInInjectionContext(() => {
      authInterceptor(request, next).subscribe();
    });

    expect(forwardedRequests[0]?.withCredentials).toBe(true);
  });

  it('clears session and redirects on 401', () => {
    const request = new HttpRequest('GET', '/api/v1/auth/me');
    const next: HttpHandlerFn = () =>
      throwError(() => new HttpErrorResponse({ status: 401 }));

    TestBed.runInInjectionContext(() => {
      authInterceptor(request, next).subscribe({ error: () => undefined });
    });

    expect(authService.clearSession).toHaveBeenCalled();
    expect(router.navigate).toHaveBeenCalledWith(['/login']);
  });
});
