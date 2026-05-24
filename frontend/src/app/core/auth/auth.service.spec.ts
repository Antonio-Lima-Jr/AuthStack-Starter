import { TestBed } from '@angular/core/testing';
import { HttpClient } from '@angular/common/http';
import { of } from 'rxjs';

import { AuthService } from './auth.service';

describe('AuthService', () => {
  const httpClient = {
    get: vi.fn(),
    post: vi.fn(),
  };

  beforeEach(() => {
    httpClient.get.mockReset();
    httpClient.post.mockReset();

    TestBed.configureTestingModule({
      providers: [
        {
          provide: HttpClient,
          useValue: httpClient,
        },
      ],
    });
  });

  it('starts unauthenticated', () => {
    const service = TestBed.inject(AuthService);

    expect(service.isAuthenticated()).toBe(false);
  });

  it('logs in through the backend without handling tokens', () => {
    const service = TestBed.inject(AuthService);
    httpClient.post.mockReturnValue(
      of({
        user: {
          id: 'user-id',
          keycloak_subject: 'kc-sub',
          username: 'admin',
          name: 'Admin',
          email: null,
          roles: ['ADMIN'],
          permissions: ['tasks:read', 'tasks:write'],
        },
      }),
    );

    service.login({ username: 'admin', password: 'admin123' }).subscribe((user) => {
      expect(user.username).toBe('admin');
    });

    expect(httpClient.post).toHaveBeenCalledWith(
      '/api/v1/auth/login',
      {
        username: 'admin',
        password: 'admin123',
      },
      { withCredentials: true },
    );
    expect(service.isAuthenticated()).toBe(true);
  });
});
