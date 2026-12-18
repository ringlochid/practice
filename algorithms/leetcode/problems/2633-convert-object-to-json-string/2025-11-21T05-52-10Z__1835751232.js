/**
 * @param {null|boolean|number|string|Array|Object} object
 * @return {string}
 */
var jsonStringify = function(object) {
    if (object === null){
        return "null";
    }
    const is_array = Array.isArray(object);
    const is_object = (typeof object === "object");
    if (!is_array && !is_object){
        if (typeof object === "string"){
            return `"${object}"`;
        }
        return object.toString();
    }
    let res = "[";
    if (is_array){
        if (object.length === 0){
            return '[]';
        }
        for (let i = 0; i < object.length; i++){
            const currstring = jsonStringify(object[i]);
            res = (i === object.length - 1)? res + currstring + ']': res + currstring + ',';
        }
        return res;
    }
    res = "{";
    const obj_keys = Object.keys(object);
    if (obj_keys.length === 0){
        return "{}";
    }
    for(let i = 0; i < obj_keys.length; i++){
        const curr_key = obj_keys[i];
        res = res + `"${curr_key}"` + ':';
        const currstring = jsonStringify(object[curr_key]);
        res = (i === obj_keys.length - 1)? res + currstring + '}': res + currstring + ','; 
    }
    return res;
};