import { ChangeDetectionStrategy, Component, OnInit, computed, inject, signal } from '@angular/core';
import { Router } from '@angular/router';

import { AuthService } from '../../core/auth/auth.service';
import { ApiInfoResponse, ApiService } from '../../core/services/api.service';

interface BusinessModule {
  name: string;
  description: string;
  status: 'base' | 'next';
}

@Component({
  selector: 'app-dashboard',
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
  protected readonly modules: BusinessModule[] = [
    {
      name: 'PDV e vendas',
      description: 'Venda de balcão, retirada e pedidos registrados manualmente.',
      status: 'next',
    },
    {
      name: 'Caixa',
      description: 'Abertura, fechamento e conferência da operação diária.',
      status: 'next',
    },
    {
      name: 'Produtos e estoque',
      description: 'Cadastro de itens, preços e movimentações de estoque.',
      status: 'next',
    },
    {
      name: 'Clientes e delivery',
      description: 'Clientes, endereços e entregas simples para a V1.',
      status: 'next',
    },
    {
      name: 'Vasilhame',
      description: 'Controle futuro de retornáveis Coca-Cola.',
      status: 'next',
    },
    {
      name: 'Relatórios',
      description: 'Indicadores básicos da operação local.',
      status: 'base',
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
