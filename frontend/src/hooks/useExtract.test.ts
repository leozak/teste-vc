import { describe, it, expect, vi, beforeEach } from 'vitest';
import { useExtract } from './useExtract';
import { renderHook, act } from '@testing-library/react';

describe('useExtract hook', () => {
  beforeEach(() => {
    vi.stubGlobal('fetch', vi.fn());
  });

  it('handles successful extraction', async () => {
    const mockResponse = { content: 'Extracted text' };
    (global.fetch as any).mockResolvedValue({
      ok: true,
      json: async () => mockResponse,
    });
    const { result } = renderHook(() => useExtract());
    await act(async () => {
      await result.current.extract('https://example.com');
    });
    expect(result.current.loading).toBe(false);
    expect(result.current.error).toBeNull();
    expect(result.current.data).toBe('Extracted text');
  });

  it('handles error response', async () => {
    (global.fetch as any).mockResolvedValue({
      ok: false,
      json: async () => ({ detail: 'Bad request' }),
    });
    const { result } = renderHook(() => useExtract());
    await act(async () => {
      await result.current.extract('https://badurl');
    });
    expect(result.current.loading).toBe(false);
    expect(result.current.error).toBe('Bad request');
    expect(result.current.data).toBe('');
  });
});
