---
id: "nestjs-exception-filter"
title: "NestJS 全局异常过滤器最佳实践"
category: "backend/nestjs"
tags: ["error-handling", "exception-filter", "logging", "http"]
difficulty: "intermediate"
created: "2025-04-18"
updated: "2025-04-18"
related: ["nestjs-interceptor", "winston-logger", "http-status-codes"]
---

# NestJS 全局异常过滤器

## 适用场景

- 需要统一处理所有 HTTP 异常
- 希望自定义错误响应格式
- 需要记录错误日志并追踪
- 生产环境需要隐藏敏感错误信息

## 核心内容

### 基础异常过滤器

```typescript
import {
  ExceptionFilter,
  Catch,
  ArgumentsHost,
  HttpException,
  HttpStatus,
} from '@nestjs/common';
import { Request, Response } from 'express';

@Catch()
export class AllExceptionsFilter implements ExceptionFilter {
  catch(exception: unknown, host: ArgumentsHost): void {
    const ctx = host.switchToHttp();
    const response = ctx.getResponse<Response>();
    const request = ctx.getRequest<Request>();

    const status =
      exception instanceof HttpException
        ? exception.getStatus()
        : HttpStatus.INTERNAL_SERVER_ERROR;

    const message =
      exception instanceof HttpException
        ? exception.getResponse()
        : 'Internal server error';

    response.status(status).json({
      statusCode: status,
      timestamp: new Date().toISOString(),
      path: request.url,
      message: typeof message === 'string' ? message : (message as any).message,
    });
  }
}
```

### 生产环境增强版

```typescript
import { Logger } from '@nestjs/common';
import { v4 as uuidv4 } from 'uuid';

@Catch()
export class ProductionExceptionsFilter implements ExceptionFilter {
  private readonly logger = new Logger(ProductionExceptionsFilter.name);

  catch(exception: unknown, host: ArgumentsHost): void {
    const ctx = host.switchToHttp();
    const response = ctx.getResponse<Response>();
    const request = ctx.getRequest<Request>();
    const errorId = uuidv4();

    // 记录详细错误（内部使用）
    this.logger.error({
      errorId,
      path: request.url,
      method: request.method,
      body: request.body,
      query: request.query,
      error: exception instanceof Error ? exception.stack : exception,
    });

    const status =
      exception instanceof HttpException
        ? exception.getStatus()
        : HttpStatus.INTERNAL_SERVER_ERROR;

    // 生产环境不暴露内部错误
    const isHttpException = exception instanceof HttpException;
    const message = isHttpException
      ? (exception.getResponse() as any).message || exception.message
      : 'Internal server error';

    response.status(status).json({
      statusCode: status,
      errorId,  // 用户可凭此 ID 查询详细日志
      message: isHttpException ? message : 'An unexpected error occurred',
      timestamp: new Date().toISOString(),
    });
  }
}
```

### 注册全局过滤器

```typescript
// main.ts
import { NestFactory } from '@nestjs/core';
import { AppModule } from './app.module';
import { ProductionExceptionsFilter } from './filters/production-exceptions.filter';

async function bootstrap() {
  const app = await NestFactory.create(AppModule);
  
  // 注册全局异常过滤器
  app.useGlobalFilters(new ProductionExceptionsFilter());
  
  await app.listen(3000);
}
bootstrap();
```

### 模块级过滤器

```typescript
// 特定模块使用
@Module({
  providers: [
    {
      provide: APP_FILTER,
      useClass: ProductionExceptionsFilter,
    },
  ],
})
export class AppModule {}
```

## 关键要点

1. **始终使用 `@Catch()` 不带参数** 捕获所有异常，包括非 HTTP 异常
2. **区分开发和生产环境**：开发环境可返回堆栈，生产环境必须隐藏
3. **生成错误追踪 ID**：便于日志系统中定位问题
4. **记录完整上下文**：请求路径、参数、用户 ID 等有助于排查

## 常见坑点

❌ **不要直接暴露堆栈信息**：
```typescript
// 错误！生产环境会暴露敏感信息
response.status(500).json({
  error: exception.stack,  // 危险！
});
```

✅ **正确做法**：
```typescript
// 内部记录完整错误
this.logger.error(exception.stack);

// 客户端只返回友好消息
response.status(500).json({
  message: 'An unexpected error occurred',
  errorId: uuidv4(),  // 用于内部查询
});
```

❌ **不要忽略非 HTTP 异常**：
```typescript
// 错误！只捕获 HttpException
@Catch(HttpException)  // 会漏掉数据库错误等
```

✅ **正确做法**：
```typescript
// 捕获所有异常
@Catch()  // 捕获任何类型的异常
```

## 性能考虑

- 异常过滤器本身开销很小
- 主要性能影响来自日志记录
- 建议异步发送日志，避免阻塞响应

## 延伸阅读

- [NestJS 官方文档 - 异常过滤器](https://docs.nestjs.com/exception-filters)
- [[nestjs-interceptor|拦截器配合使用]]
- [[winston-logger|Winston 日志配置]]
- [HTTP 状态码最佳实践](https://developer.mozilla.org/en-US/docs/Web/HTTP/Status)

## 版本历史

| 日期 | 版本 | 变更内容 |
|------|------|----------|
| 2025-04-18 | 1.0.0 | 初始版本 |
