/**
 * @param {Function} fn
 * @param {number} wait  milliseconds
 * @param {{leading?: boolean, trailing?: boolean}} [opts]
 * @return {Function & { cancel: () => void, flush: () => void }}
 */
function debounce(fn, wait, opts = {}) {
    const { leading = false, trailing = true } = opts;
    let timer = null;
    let lastArgs, lastThis;
    let leadingCalled = false;

    const invoke = () => {
        timer = null;
        if (trailing && lastArgs) {
            fn.apply(lastThis, lastArgs);
            lastArgs = lastThis = null;
        }
        leadingCalled = false;
    };

    function debounced(...args) {
        lastArgs = args;
        lastThis = this;

        if (timer) clearTimeout(timer);

        if (leading && !leadingCalled) {
            leadingCalled = true;
            fn.apply(lastThis, lastArgs);
            lastArgs = lastThis = null;
        }

        timer = setTimeout(invoke, wait);
    }

    debounced.cancel = () => {
        if (timer) clearTimeout(timer);
        timer = null;
        lastArgs = lastThis = null;
        leadingCalled = false;
    };

    debounced.flush = () => {
        if (timer) {
            clearTimeout(timer);
            invoke();
        }
    };

    return debounced;
}

/**
 * const log = debounce(console.log, 100);
 * log('Hello'); // cancelled
 * log('Hello'); // cancelled
 * log('Hello'); // Logged at t=100ms
 */