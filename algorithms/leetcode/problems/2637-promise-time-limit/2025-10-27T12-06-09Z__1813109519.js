/**
 * @param {Function} fn
 * @param {number} t
 * @return {Function}
 */
var timeLimit = function (fn, t) {

    return async function (...args) {
        return new Promise((resolve, reject) => {

            const id = setTimeout(() => reject("Time Limit Exceeded"), t);

            Promise.resolve(fn.apply(this, args))
                .then((val) => { clearTimeout(id); resolve(val); })
                .catch((err) => { clearTimeout(id); reject(err); });
        });

    }
};

/**
 * const limited = timeLimit((t) => new Promise(res => setTimeout(res, t)), 100);
 * limited(150).catch(console.log) // "Time Limit Exceeded" at t=100ms
 */