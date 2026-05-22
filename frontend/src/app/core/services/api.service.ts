import { HttpClient } from '@angular/common/http';
import { Injectable, inject } from '@angular/core';
import { Observable } from 'rxjs';

export interface ApiHealthResponse {
  status: string;
}

export interface ApiInfoResponse {
  app_name: string;
  app_env: string;
  app_version: string;
}

@Injectable({ providedIn: 'root' })
export class ApiService {
  private readonly http = inject(HttpClient);
  private readonly baseUrl = '/api/v1';

  getHealth(): Observable<ApiHealthResponse> {
    return this.http.get<ApiHealthResponse>(`${this.baseUrl}/health`);
  }

  getInfo(): Observable<ApiInfoResponse> {
    return this.http.get<ApiInfoResponse>(`${this.baseUrl}/info`);
  }
}
