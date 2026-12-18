/**
 * @param {Array} arr1
 * @param {Array} arr2
 * @return {Array}
 */
var join = function (arr1, arr2) {
    const byId = new Map();

    for (const obj of arr1) {
        byId.set(obj.id, { ...obj });
    }
    for (const obj of arr2) {
        const id = obj.id;
        byId.set(id, { ...(byId.get(id) || {}), ...obj });
    }

    return Array.from(byId.values()).sort((a, b) => a.id - b.id);
};
