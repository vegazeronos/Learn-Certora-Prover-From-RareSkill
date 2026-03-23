methods{
    function min(uint256 x, uint256 y) external returns (uint256) envfree;
    function zeroFloorSub(uint256 x, uint256 y) external returns (uint256) envfree;
}

rule check_min_always_show_min(uint256 x, uint256 y){
    // todo: assert if x <= y then assert min(x, y) == x , otherwise assert min(x, y) == y
    // pre call statement / requirement

    // action
    if(x <= y){
        // assert
        assert (min(x,y) == x);
    }else{
        // assert
        assert(min(x,y) == y);
    }

    // post call statement
}

//TODO: Verify min function
// verify min show the right choice, contra with max before

//TODO: Verify zeroFloorSub
// returns max(0, x - y). In other words, if x is less than y, it returns 0. Otherwise, it returns x - y.