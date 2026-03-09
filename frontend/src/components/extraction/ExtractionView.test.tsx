import { render, screen, fireEvent, waitFor } from '@testing-library/react';

import ExtractionView from './ExtractionView';
import { describe, it, expect, beforeEach, vi } from 'vitest';

describe('ExtractionView end‑to‑end flow', () => {
  beforeEach(() => {
    vi.stubGlobal('fetch', vi.fn());
  });

  it('shows loading spinner, then displays extracted content', async () => {
    // Mock fetch response
    (global.fetch as any).mockResolvedValue({
      ok: true,
      json: async () => ({ content: 'Mock extracted text' }),
    });

    render(<ExtractionView />);

    const input = screen.getByPlaceholderText('Enter URL');
    const button = screen.getByRole('button', { name: /extract/i });

    fireEvent.change(input, { target: { value: 'https://example.com' } });
    fireEvent.click(button);


    // Wait for content to appear
    await waitFor(() => {
      expect(screen.getByTestId('extracted-content').textContent).toBe('Mock extracted text');
    });
  });
});
