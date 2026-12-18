/**
 * @param {Array<Function>} functions
 * @return {Promise<any>}
 */
var promiseAll = function (functions) {
    return new Promise((resolve, reject) => {
        func_len = functions.length;
        if (func_len === 0){
            resolve([])
            return;
        }
        const res = new Array(functions.length).fill(null);
        let curr = 0;

        functions.forEach(async (func, idx) => {
            try{
                const val = await func();
                res[idx] = val;
                curr ++;
                if (curr === func_len){
                    resolve(res);
                }
            }
            catch(err){
                reject(err);
            }
        });
    });
};

/**
 * const promise = promiseAll([() => new Promise(res => res(42))])
 * promise.then(console.log); // [42]
 */