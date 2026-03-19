methods {
    function add(uint256 x, uint256 y) external returns (uint256) envfree;
    function divide(uint256 x, uint256 y) external returns (uint256) envfree;
}

rule check_add_should_return_true(uint x, uint y){
    //action
    uint256 z = add@withrevert(x, y);

    //assert
    assert(z == x + y);
}

rule check_add_should_revert(uint x, uint y){
    //pre requirement
    require(x + y > max_uint256, "this to check will it revert if its overflow");

    //action
    add@withrevert(x ,y);

    //assert
    assert lastReverted;
}

rule check_add_should_not_revert(uint x, uint y){
    //pre requirement
    require(x + y <= max_uint256, "this to check there wont be an overflow or underflow or revert when calculating this range");

    //action
    add@withrevert(x ,y);

    //assert
    assert !lastReverted;
}

rule check_add_and_divide_have_different_result(uint x, uint y){
    // pre requirement
    require(y == 0);

    //action
    add@withrevert(x,y);
    bool addStatus = lastReverted;

    divide@withrevert(x,y);
    bool divideStatus = lastReverted;

    //assert
    assert addStatus == false;
    assert divideStatus == true;
}