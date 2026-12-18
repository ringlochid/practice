/**
 * @param {null|boolean|number|string|Array|Object} o1
 * @param {null|boolean|number|string|Array|Object} o2
 * @return {boolean}
 */
var areDeeplyEqual = function(o1, o2) {
    if (o1 === null || o2 === null) {
        return o1 === o2;
    }

    if (Array.isArray(o1)){
        if (!Array.isArray(o2)){
            return false;
        }
        if (o1.length !== o2.length){
            return false;
        }
        for (let i = 0; i < o1.length; i++){
            if (!areDeeplyEqual(o1[i], o2[i])){
                return false;
            }
        }
    }
    else if (typeof o1 === 'object'){
        if (typeof o2 !== 'object' || o2 === null || Array.isArray(o2)){
            return false;
        }

        const k1 = Object.keys(o1);
        const k2 = Object.keys(o2);
        if (k1.length !== k2.length) return false;

        for (let key of k1){
            if (!o2.hasOwnProperty(key)) return false;
            if (!areDeeplyEqual(o1[key], o2[key])){
                return false;
            }
        }
    }
    else{
        if (o1 !== o2){
            return false;
        }
    }
    return true;
};
