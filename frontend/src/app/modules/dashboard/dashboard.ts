import {
  ChangeDetectionStrategy,
  Component,
  OnInit,
  computed,
  inject,
  signal,
} from '@angular/core';
import { Router, RouterLink } from '@angular/router';

import { AuthService } from '../../core/auth/auth.service';
import { ApiInfoResponse, ApiService } from '../../core/services/api.service';

interface StarterModule {
  name: string;
  description: string;
  status: 'ready' | 'example';
}

@Component({
  selector: 'app-dashboard',
  imports: [RouterLink],
  templateUrl: './dashboard.html',
  styleUrl: './dashboard.scss',
  changeDetection: ChangeDetectionStrategy.OnPush,
})
export class Dashboard implements OnInit {
  private readonly api = inject(ApiService);
  private readonly auth = inject(AuthService);
  private readonly router = inject(Router);

  protected readonly appInfo = signal<ApiInfoResponse | null>(null);
  protected readonly status = signal<'loading' | 'ready' | 'error'>('loading');
  protected readonly user = this.auth.user;
  protected readonly appVersion = computed(() => this.appInfo()?.app_version ?? '0.1.0');
  protected readonly environmentLabel = computed(() => this.appInfo()?.app_env ?? 'local');
  protected readonly modules: StarterModule[] = [
    {
      name: 'Autenticação',
      description: 'Login via backend, sessão HTTP-only e integração Keycloak.',
      status: 'ready',
    },
    {
      name: 'RBAC mínimo',
      description: 'Roles e permissões calculadas no backend para proteger APIs.',
      status: 'ready',
    },
    {
      name: 'Auditoria',
      description: 'Eventos básicos para login, logout, refresh e ações protegidas.',
      status: 'ready',
    },
    {
      name: 'Tasks',
      description: 'CRUD de exemplo para demonstrar uma feature protegida.',
      status: 'example',
    },
  ];

  ngOnInit(): void {
    this.api.getInfo().subscribe({
      next: (info) => {
        this.appInfo.set(info);
        this.status.set('ready');
      },
      error: () => {
        this.status.set('error');
      },
    });
  }

  protected logout(): void {
    this.auth.logout().subscribe({
      next: () => void this.router.navigate(['/login']),
      error: () => void this.router.navigate(['/login']),
    });
  }
}
