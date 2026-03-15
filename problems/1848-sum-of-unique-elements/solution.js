/**
 * @param {number[]} nums
 * @return {number}
 */
var sumOfUnique = function(nums) {
    let unique = new Set();
    let duplicates = new Set();

    for(let num of nums){

        if(duplicates.has(num)){
            continue;
        }

        if(unique.has(num)){
            unique.delete(num);
            duplicates.add(num);
        }
        else{
            unique.add(num);
        }
    }

    let sum = 0;

    for(let val of unique){
        sum += val;
    }

    return sum;;
};
