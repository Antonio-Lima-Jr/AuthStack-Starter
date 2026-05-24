import { ComponentFixture, TestBed } from '@angular/core/testing';
import { provideRouter } from '@angular/router';
import { of } from 'rxjs';

import { AuthService } from '../../core/auth/auth.service';
import { Login } from './login';

describe('Login', () => {
  let fixture: ComponentFixture<Login>;
  const authService = {
    login: vi.fn(),
  };

  beforeEach(async () => {
    authService.login.mockReset();
    authService.login.mockReturnValue(
      of({
        id: 'user-id',
        keycloak_subject: 'kc-sub',
        username: 'admin',
        name: 'Admin',
        email: null,
        roles: ['ADMIN'],
        permissions: ['tasks:read', 'tasks:write'],
      }),
    );

    await TestBed.configureTestingModule({
      imports: [Login],
      providers: [provideRouter([]), { provide: AuthService, useValue: authService }],
    }).compileComponents();

    fixture = TestBed.createComponent(Login);
  });

  it('renders the secure access form without calling Keycloak', () => {
    fixture.detectChanges();

    const compiled = fixture.nativeElement as HTMLElement;
    expect(compiled.textContent).toContain('Acesso seguro');
    expect(compiled.textContent).toContain('backend FastAPI');
  });

  it('submits credentials to AuthService', () => {
    fixture.detectChanges();

    fixture.componentInstance['loginForm'].setValue({
      username: 'admin',
      password: 'admin123',
    });
    fixture.nativeElement.querySelector('form').dispatchEvent(new Event('submit'));

    expect(authService.login).toHaveBeenCalledWith({
      username: 'admin',
      password: 'admin123',
    });
  });
});
