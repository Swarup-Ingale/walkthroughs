/**
 * @param {Array} arr
 * @param {number} depth
 * @return {Array}
 */
var flat = function (arr, n) {
    if (n === 0) {
        return arr;
    }

    const result = [];

    // Helper function to traverse the array and track current depth
    function flatten(currentArr, depth) {
        for (const item of currentArr) {
            if (Array.isArray(item) && depth < n) {
                // Recursively flatten the sub-array and increment depth
                flatten(item, depth + 1);
            } else {
                // Push integers or sub-arrays that have reached the depth limit
                result.push(item);
            }
        }
    }

    flatten(arr, 0);
    return result;
};