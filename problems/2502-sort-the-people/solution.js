/**
 * @param {string[]} names
 * @param {number[]} heights
 * @return {string[]}
 */
var sortPeople = function(names, heights) {
    let n=names.length;
   
  let nums=[];
  let map=new Map();
 
  for(let i=0;i<names.length;i++){
    map.set(heights[i],(names[i]));
  } 

      heights.sort((a,b)=>a-b);
  for(let i=heights.length-1;i>=0;i--){
    nums.push(map.get(heights[i]))
  } 
  return nums;
};
