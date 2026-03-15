/**
 * @param {string} sentence
 * @return {boolean}
 */
var checkIfPangram = function(sentence) {
    let set=new Set();
    for(let j=0;j<sentence.length;j++){
        set.add(sentence[j])
    }
    return set.size==26;
};
