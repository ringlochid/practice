/**
 * @param {Generator} generator
 * @return {[Function, Promise]}
 */
var cancellable = function (generator) {
    let cancelled = false;

    const cancel = () => {
        cancelled = true;
    };

    const promise = (async () => {
        let next = generator.next();

        while (!next.done) {
            try {
                const val = await next.value;
                next = cancelled
                    ? generator.throw("Cancelled")
                    : generator.next(val);
            } catch (err) {
                next = generator.throw(err);
            }
        }

        return next.value;
    })();

    return [cancel, promise];
};

/**
 * function* tasks() {
 *   const val = yield new Promise(resolve => resolve(2 + 2));
 *   yield new Promise(resolve => setTimeout(resolve, 100));
 *   return val + 1;
 * }
 * const [cancel, promise] = cancellable(tasks());
 * setTimeout(cancel, 50);
 * promise.catch(console.log); // logs "Cancelled" at t=50ms
 */