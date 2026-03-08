import { render, screen, fireEvent } from '@testing-library/react';
import UrlInput from './UrlInput';

describe('UrlInput component', () => {
  test('valid URL enables submit button and hides error', () => {
    render(<UrlInput />);
    const input = screen.getByPlaceholderText('Enter URL') as HTMLInputElement;
    const button = screen.getByRole('button', { name: /submit/i }) as HTMLButtonElement;

    // initially invalid
    fireEvent.change(input, { target: { value: 'example' } });
    expect(screen.getByText('Please enter a valid HTTP/HTTPS URL')).toBeInTheDocument();
    expect(button).toBeDisabled();

    // valid URL
    fireEvent.change(input, { target: { value: 'https://example.com' } });
    expect(screen.queryByText('Please enter a valid HTTP/HTTPS URL')).toBeNull();
    expect(button).toBeEnabled();
  });

  test('edge cases: empty string disables button', () => {
    render(<UrlInput />);
    const input = screen.getByPlaceholderText('Enter URL') as HTMLInputElement;
    const button = screen.getByRole('button', { name: /submit/i }) as HTMLButtonElement;
    fireEvent.change(input, { target: { value: '' } });
    expect(button).toBeDisabled();
  });
});
