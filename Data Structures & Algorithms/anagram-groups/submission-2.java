class Solution {
    public List<List<String>> groupAnagrams(String[] strs) {

        //loop through every string -> sort -> that will be key 
        //going to need hashmap; if fits key add to list

        List<List<String>> res = new ArrayList<>();

        Map<String,List<String>> dict = new HashMap<>();

        for (String s: strs){
            
            char [] chars = s.toCharArray();
            Arrays.sort(chars);
            String sortedS = new String(chars);

            dict.computeIfAbsent(sortedS, k -> new ArrayList<>()).add(s);

            // if (!dict.containsKey(sortedS)){
            //     List<String> list = new ArrayList<>();
            //     list.add(s);
            //     dict.put(sortedS,list);
            // }

            // else {
            //     dict.get(sortedS).add(s);
            // }

        }

        for (List<String> strings : dict.values()){
            res.add(strings);
        }





        return res;
    }
}
