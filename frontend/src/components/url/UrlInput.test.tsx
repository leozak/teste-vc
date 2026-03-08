import { render, screen, fireEvent } from '@testing-library/react';

import { describe, test, expect } from 'vitest';


import UrlInput from './UrlInput';

describe('UrlInput component', () => {
  test('valid URL enables submit button and hides error', () => {
    render(<UrlInput />);
    const input = screen.getAllByPlaceholderText('Enter URL')[0] as HTMLInputElement;
    const button = screen.getAllByRole('button', { name: /submit/i })[0] as HTMLButtonElement;

    // initially invalid
    fireEvent.change(input, { target: { value: 'example' } });
    expect(screen.getByText('Please enter a valid HTTP/HTTPS URL')).toBeTruthy();
    expect(button.disabled).toBe(true);

    // valid URL
    fireEvent.change(input, { target: { value: 'https://example.com' } });
    expect(screen.queryByText('Please enter a valid HTTP/HTTPS URL')).toBeNull();
    expect(button.disabled).toBe(false);
  });

  test('edge cases: empty string disables button', () => {
    render(<UrlInput />);
    const input = screen.getAllByPlaceholderText('Enter URL')[0] as HTMLInputElement;
    const button = screen.getAllByRole('button', { name: /submit/i })[0] as HTMLButtonElement;
    fireEvent.change(input, { target: { value: '' } });
    expect(button.disabled).toBe(true);
  });
});
