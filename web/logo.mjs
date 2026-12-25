import { modelLab, modelLogo } from './data.mjs';

// A literal, neutral text placeholder is not a brand mark. It keeps the
// organization column aligned without implying that a license has been found.
export function logoInitials(lab) {
  const words = String(lab ?? '').match(/[a-z0-9]+/gi) || [];
  return (words.length > 1 ? words[0][0] + words[1][0] : (words[0] || '?').slice(0, 2)).toUpperCase();
}

export function createModelLogo(index, id, { missingLabel = 'Verified logo unavailable', theme = 'light' } = {}) {
  const lab = modelLab(id);
  const fallback = () => {
    const mark = document.createElement('span');
    mark.className = 'lab-logo lab-logo-fallback';
    mark.setAttribute('title', missingLabel);
    mark.setAttribute('aria-hidden', 'true');
    mark.textContent = logoInitials(lab);
    return mark;
  };
  const resource = modelLogo(index, id, theme);
  if (!resource) return fallback();
  const image = document.createElement('img');
  image.className = 'lab-logo';
  image.setAttribute('alt', '');
  image.setAttribute('aria-hidden', 'true');
  image.setAttribute('width', '20');
  image.setAttribute('height', '20');
  image.setAttribute('loading', 'lazy');
  image.setAttribute('referrerpolicy', 'no-referrer');
  image.setAttribute('style', `background: ${resource.background}`);
  image.addEventListener('error', () => image.replaceWith(fallback()), { once: true });
  image.setAttribute('src', resource.url);
  return image;
}
