/**
 * @param {number} n
 * @return {number}
 */
var countPrimes = function(n) {
    if(n==0 ||n==1){
        return 0;
    }
    let prime=new Array(n).fill(true);
    let i=0;
    let count=0;
    for( i=2;i<=Math.sqrt(n);i++){
        if(prime[i]){
            for(let j=i*i;j<n;j+=i){
                prime[j]=false;
            }
        }
    }
    
    for(let m=2;m<n;m++){
      if(prime[m]){
        count++;
        // return i;
      }  
    
    }
    return count;
    
};
