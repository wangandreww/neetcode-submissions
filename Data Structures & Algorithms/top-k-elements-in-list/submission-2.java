class Solution {
    public int[] topKFrequent(int[] nums, int k) {
        
    Map <Integer, Integer> counts = new HashMap<>();

    for (int i: nums){
        counts.put(i , counts.getOrDefault(i,0) + 1);
    }

    //hashmap with counts of elements 

    PriorityQueue<int[]> heap = new PriorityQueue<>((a,b)->a[1]-b[1]);

    for (Map.Entry<Integer,Integer> entry : counts.entrySet()){
        heap.offer(new int[]{entry.getKey(),entry.getValue()});

        if (heap.size() > k){
            heap.poll();
        }
    }

    int[] res = new int[k];
    for (int i = 0; i < k; i++){
        res[i] = heap.poll()[0];
    }
    return res;

    }
}
