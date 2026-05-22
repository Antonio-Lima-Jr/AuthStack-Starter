import { TestBed } from '@angular/core/testing';

import { AuthService } from './auth.service';

describe('AuthService', () => {
  it('starts unauthenticated', () => {
    const service = TestBed.inject(AuthService);

    expect(service.isAuthenticated()).toBe(false);
  });

  it('keeps login as a backend-owned placeholder', () => {
    const service = TestBed.inject(AuthService);

    expect(() => service.login()).toThrowError(/backend FastAPI/);
  });
});
