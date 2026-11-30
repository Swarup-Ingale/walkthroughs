/**
 * @param {Object|Array} obj
 * @return {Object|Array}
 */
var compactObject = function(obj) {
    if (obj === null || typeof obj !== 'object') {
        return obj;
    }

    // 2. Handle Arrays: Filter out falsy values and recursively compact elements
    if (Array.isArray(obj)) {
        const compactedArray = [];
        for (let i = 0; i < obj.length; i++) {
            const val = compactObject(obj[i]);
            if (Boolean(val)) {
                compactedArray.push(val);
            }
        }
        return compactedArray;
    }

    // 3. Handle Objects: Recursively compact values and keep only truthy ones
    const compactedObj = {};
    for (const key in obj) {
        if (Object.prototype.hasOwnProperty.call(obj, key)) {
            const val = compactObject(obj[key]);
            if (Boolean(val)) {
                compactedObj[key] = val;
            }
        }
    }

    return compactedObj;
};