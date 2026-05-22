import { ComponentFixture, TestBed } from '@angular/core/testing';
import { provideRouter } from '@angular/router';
import { of, throwError } from 'rxjs';

import { AuthService } from '../../core/auth/auth.service';
import { ApiService } from '../../core/services/api.service';
import { Dashboard } from './dashboard';

describe('Dashboard', () => {
  const apiService = {
    getInfo: vi.fn(),
  };
  const authService = {
    user: () => ({
      id: 'user-id',
      keycloak_subject: 'kc-sub',
      username: 'admin',
      name: 'Admin',
      email: null,
      roles: ['ADMIN_DONO'],
    }),
    logout: vi.fn(),
  };

  async function createComponent(): Promise<ComponentFixture<Dashboard>> {
    await TestBed.configureTestingModule({
      imports: [Dashboard],
      providers: [
        provideRouter([]),
        {
          provide: ApiService,
          useValue: apiService,
        },
        {
          provide: AuthService,
          useValue: authService,
        },
      ],
    }).compileComponents();

    return TestBed.createComponent(Dashboard);
  }

  beforeEach(() => {
    apiService.getInfo.mockReset();
    authService.logout.mockReset();
    authService.logout.mockReturnValue(of({ message: 'ok' }));
  });

  it('renders the PDV dashboard modules and backend status', async () => {
    apiService.getInfo.mockReturnValue(
      of({
        app_name: 'PDV Distribuidora',
        app_env: 'local',
        app_version: '0.1.0',
      }),
    );
    const fixture = await createComponent();

    fixture.detectChanges();

    const compiled = fixture.nativeElement as HTMLElement;
    expect(compiled.textContent).toContain('PDV Distribuidora de Bebidas');
    expect(compiled.textContent).toContain('Backend conectado');
    expect(compiled.textContent).toContain('PDV e vendas');
  });

  it('shows an explicit backend error state', async () => {
    apiService.getInfo.mockReturnValue(throwError(() => new Error('offline')));
    const fixture = await createComponent();

    fixture.detectChanges();

    const compiled = fixture.nativeElement as HTMLElement;
    expect(compiled.textContent).toContain('Backend indisponível');
  });
});
