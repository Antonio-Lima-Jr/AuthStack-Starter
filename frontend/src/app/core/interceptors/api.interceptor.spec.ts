import { HttpHandlerFn, HttpRequest, HttpResponse } from '@angular/common/http';
import { of } from 'rxjs';

import { apiInterceptor } from './api.interceptor';

describe('apiInterceptor', () => {
  it('adds credentials to backend requests', () => {
    const request = new HttpRequest('GET', '/api/v1/health');
    const forwardedRequests: HttpRequest<unknown>[] = [];
    const next: HttpHandlerFn = (handledRequest) => {
      forwardedRequests.push(handledRequest);
      return of(new HttpResponse({ status: 200 }));
    };

    apiInterceptor(request, next).subscribe();

    expect(forwardedRequests[0]?.withCredentials).toBe(true);
  });
});
