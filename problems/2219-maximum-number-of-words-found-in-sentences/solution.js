/**
 * @param {string[]} sentences
 * @return {number}
 */
var mostWordsFound = function(sentences) {
  let finalCount=0;
  for(let i=0;i<sentences.length;i++){
    let now=sentences[i].split(" ");
    let count=0;
    for(let j=0;j<now.length;j++){
      count++;
    }
    if(count>finalCount){
      finalCount=count;
    }
  }
  return finalCount;
  }
  

