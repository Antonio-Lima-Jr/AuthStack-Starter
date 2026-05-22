import { Injectable, signal } from '@angular/core';

@Injectable({ providedIn: 'root' })
export class AuthService {
  private readonly authenticated = signal(false);

  isAuthenticated(): boolean {
    return this.authenticated();
  }

  login(): void {
    throw new Error('Login real deve ser implementado via backend FastAPI.');
  }

  logout(): void {
    this.authenticated.set(false);
  }
}
