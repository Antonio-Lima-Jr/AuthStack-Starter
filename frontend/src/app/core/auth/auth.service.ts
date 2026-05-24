import { HttpClient } from '@angular/common/http';
import { Injectable, computed, inject, signal } from '@angular/core';
import { Observable, catchError, map, of, tap, throwError } from 'rxjs';

import { AuthenticatedUser, LoginRequest, LoginResponse, MessageResponse } from './auth.models';

@Injectable({ providedIn: 'root' })
export class AuthService {
  private readonly http = inject(HttpClient);
  private readonly baseUrl = '/api/v1/auth';
  private readonly currentUser = signal<AuthenticatedUser | null>(null);

  readonly user = this.currentUser.asReadonly();
  readonly authenticated = computed(() => this.currentUser() !== null);

  isAuthenticated(): boolean {
    return this.authenticated();
  }

  login(credentials: LoginRequest): Observable<AuthenticatedUser> {
    return this.http
      .post<LoginResponse>(`${this.baseUrl}/login`, credentials, { withCredentials: true })
      .pipe(
        map((response) => response.user),
        tap((user) => this.currentUser.set(user)),
      );
  }

  logout(): Observable<MessageResponse> {
    return this.http
      .post<MessageResponse>(`${this.baseUrl}/logout`, {}, { withCredentials: true })
      .pipe(
        tap(() => this.clearSession()),
        catchError((error: unknown) => {
          this.clearSession();
          return throwError(() => error);
        }),
      );
  }

  me(): Observable<AuthenticatedUser> {
    return this.http
      .get<AuthenticatedUser>(`${this.baseUrl}/me`, { withCredentials: true })
      .pipe(tap((user) => this.currentUser.set(user)));
  }

  refresh(): Observable<MessageResponse> {
    return this.http.post<MessageResponse>(
      `${this.baseUrl}/refresh`,
      {},
      { withCredentials: true },
    );
  }

  loadSession(): Observable<boolean> {
    return this.me().pipe(
      map(() => true),
      catchError(() => {
        this.clearSession();
        return of(false);
      }),
    );
  }

  clearSession(): void {
    this.currentUser.set(null);
  }
}
