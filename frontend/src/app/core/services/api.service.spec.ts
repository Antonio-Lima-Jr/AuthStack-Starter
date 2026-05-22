import { HttpClient } from '@angular/common/http';
import { TestBed } from '@angular/core/testing';
import { of } from 'rxjs';

import { ApiService } from './api.service';

describe('ApiService', () => {
  const httpClient = {
    get: vi.fn(),
  };

  beforeEach(() => {
    httpClient.get.mockReset();

    TestBed.configureTestingModule({
      providers: [
        ApiService,
        {
          provide: HttpClient,
          useValue: httpClient,
        },
      ],
    });
  });

  it('calls backend health through the nginx api prefix and v1 version', () => {
    httpClient.get.mockReturnValue(of({ status: 'ok' }));
    const service = TestBed.inject(ApiService);

    service.getHealth().subscribe();

    expect(httpClient.get).toHaveBeenCalledWith('/api/v1/health');
  });

  it('calls backend info through the nginx api prefix and v1 version', () => {
    httpClient.get.mockReturnValue(
      of({
        app_name: 'PDV Distribuidora',
        app_env: 'local',
        app_version: '0.1.0',
      }),
    );
    const service = TestBed.inject(ApiService);

    service.getInfo().subscribe();

    expect(httpClient.get).toHaveBeenCalledWith('/api/v1/info');
  });
});
