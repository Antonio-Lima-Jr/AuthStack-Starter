import { ComponentFixture, TestBed } from '@angular/core/testing';
import { provideRouter } from '@angular/router';
import { of } from 'rxjs';

import { Tasks } from './tasks';
import { TasksService } from './tasks.service';

describe('Tasks', () => {
  let fixture: ComponentFixture<Tasks>;

  const tasksService = {
    list: vi.fn(),
    create: vi.fn(),
    update: vi.fn(),
    delete: vi.fn(),
  };

  beforeEach(async () => {
    tasksService.list.mockReturnValue(of([]));
    tasksService.create.mockReset();
    tasksService.update.mockReset();
    tasksService.delete.mockReset();

    await TestBed.configureTestingModule({
      imports: [Tasks],
      providers: [provideRouter([]), { provide: TasksService, useValue: tasksService }],
    }).compileComponents();

    fixture = TestBed.createComponent(Tasks);
    fixture.detectChanges();
  });

  it('renders the protected tasks example', () => {
    const compiled = fixture.nativeElement as HTMLElement;

    expect(compiled.textContent).toContain('Tasks');
    expect(compiled.textContent).toContain('Feature de exemplo');
  });
});
