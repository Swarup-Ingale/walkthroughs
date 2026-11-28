/**
 * @param {Array} arr1
 * @param {Array} arr2
 * @return {Array}
 */
var join = function(arr1, arr2) {
    const merged = new Map();

    for (const item of arr1) {
        merged.set(item.id, item);
    }

    for (const item of arr2) {
        if (merged.has(item.id)) {
            merged.set(item.id, { ...merged.get(item.id), ...item });
        } else {
            merged.set(item.id, item);
        }
    }

    return Array.from(merged.values()).sort((a, b) => a.id - b.id);
};