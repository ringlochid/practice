/**
 * @param {Object|Array} obj
 * @return {Object|Array}
 */
const isObjectLike = v => v !== null && typeof v === "object";
var compactObject = function(obj) {
    if (!isObjectLike(obj)){
        return obj;
    }

    if (Array.isArray(obj)){
        const res = [];
        for (let i = 0; i < obj.length; i++){
            const curr = compactObject(obj[i])
            if (isObjectLike(curr) || Boolean(curr)){
                res.push(curr);
            }
        }
        return res
    }

    const res = {};
    for (const k of Object.keys(obj)){
        const curr = compactObject(obj[k])
        if (isObjectLike(obj[k]) || Boolean(obj[k])){
            res[k] = curr
        }
    }
    return res
};