import {
  ChangeDetectionStrategy,
  Component,
  OnInit,
  computed,
  inject,
  signal,
} from '@angular/core';
import { FormBuilder, ReactiveFormsModule, Validators } from '@angular/forms';
import { RouterLink } from '@angular/router';

import { Task, TasksService } from './tasks.service';

@Component({
  selector: 'app-tasks',
  imports: [ReactiveFormsModule, RouterLink],
  templateUrl: './tasks.html',
  styleUrl: './tasks.scss',
  changeDetection: ChangeDetectionStrategy.OnPush,
})
export class Tasks implements OnInit {
  private readonly formBuilder = inject(FormBuilder);
  private readonly tasksService = inject(TasksService);

  protected readonly tasks = signal<Task[]>([]);
  protected readonly loading = signal(false);
  protected readonly error = signal<string | null>(null);
  protected readonly pendingCount = computed(
    () => this.tasks().filter((task) => !task.completed).length,
  );

  protected readonly taskForm = this.formBuilder.nonNullable.group({
    title: ['', [Validators.required, Validators.maxLength(160)]],
    description: ['', [Validators.maxLength(2000)]],
  });

  ngOnInit(): void {
    this.loadTasks();
  }

  protected loadTasks(): void {
    this.loading.set(true);
    this.error.set(null);
    this.tasksService.list().subscribe({
      next: (tasks) => {
        this.tasks.set(tasks);
        this.loading.set(false);
      },
      error: () => {
        this.error.set('Não foi possível carregar as tasks.');
        this.loading.set(false);
      },
    });
  }

  protected createTask(): void {
    if (this.taskForm.invalid) {
      this.taskForm.markAllAsTouched();
      return;
    }

    const payload = this.taskForm.getRawValue();
    this.tasksService
      .create({
        title: payload.title,
        description: payload.description || null,
      })
      .subscribe({
        next: (task) => {
          this.tasks.update((tasks) => [task, ...tasks]);
          this.taskForm.reset();
        },
        error: () => this.error.set('Não foi possível criar a task.'),
      });
  }

  protected toggleTask(task: Task): void {
    this.tasksService.update(task.id, { completed: !task.completed }).subscribe({
      next: (updated) => {
        this.tasks.update((tasks) =>
          tasks.map((item) => (item.id === updated.id ? updated : item)),
        );
      },
      error: () => this.error.set('Não foi possível atualizar a task.'),
    });
  }

  protected deleteTask(task: Task): void {
    this.tasksService.delete(task.id).subscribe({
      next: () => {
        this.tasks.update((tasks) => tasks.filter((item) => item.id !== task.id));
      },
      error: () => this.error.set('Não foi possível remover a task.'),
    });
  }
}
