methods{
    function min(uint256 x, uint256 y) external returns (uint256) envfree;
    function zeroFloorSub(uint256 x, uint256 y) external returns (uint256) envfree;
}

//TODO: Verify min function
// verify min show the right choice, contra with max before
// also using @withrevert to check is it revert or not
rule check_min_always_show_min_yadi(uint256 x, uint256 y){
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

rule check_min_always_show_min_example(uint256 x, uint256 y){
    // todo: assert if x <= y then assert min(x, y) == x , otherwise assert min(x, y) == y
    // pre call statement / requirement
    mathint expectedResult;

    if(x <= y){
        expectedResult = x;
    }else{
        expectedResult = y;
    }

    // action
    mathint realizeResult;
    realizeResult = min@withrevert(x,y);

    // post call statement
    //assert
    assert !lastReverted;
    assert expectedResult == realizeResult;   
}


//TODO: Verify zeroFloorSub
// returns max(0, x - y). In other words, if x is less than y, it returns 0. Otherwise, it returns x - y.

rule check_zero_floor_sub_return_right(uint256 x, uint256 y){
    //TODO: if x < y result should be 0, otherwise it returns x - y
    mathint expectedResult;

    if(x < y){
        expectedResult = 0;
    }else{
        expectedResult = x - y;
    }

    //action
    mathint realizeResult;
    realizeResult = zeroFloorSub@withrevert(x, y);

    //assert
    assert !lastReverted;
    assert realizeResult == expectedResult;
}

rule check_zero_floor_sub_return_below_zero(uint256 x, uint256 y){
    //TODO: if x < y result should be 0, otherwise it returns x - y
    mathint expectedResult = x - y;

    //action
    mathint realizeResult;
    realizeResult = zeroFloorSub@withrevert(x, y);

    //assert
    assert lastReverted;
    assert realizeResult == expectedResult;
}