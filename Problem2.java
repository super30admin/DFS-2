//using 2 stacks to store the numcount and string so far and curr string to append it to parent once we reach closing bracket
// space O(n*k) where n is the length of string and the repetition
// O(nXk) time complexity as we are iterating inside



class Solution {

    public String decodeString(String s) {

        Stack<Integer> numCount = new Stack<>();
        Stack<StringBuilder> strStack = new Stack<>();
        
        int currNum = 0;
        StringBuilder currString = new StringBuilder();

        for(int i = 0 ; i< s.length(); i++){

            char c = s.charAt(i);
            

            if(Character.isDigit(c)){
                currNum = currNum * 10 + c - '0';


            } else if (s.charAt(i) == '['){
                numCount.add(currNum);
                strStack.add(currString);
                currNum = 0;
                currString = new StringBuilder();
            } else if(s.charAt(i) == ']'){

                int n = numCount.pop();
                StringBuilder parent = strStack.pop();
                
                for(int j = 0; j < n ; j++){
                    parent.append(currString);

                }
                currString = parent;
                
            } else {
                currString.append(s.charAt(i));

            }
        }

        
    
        return currString.toString();


    }
}
