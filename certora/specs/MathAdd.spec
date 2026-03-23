methods {
    function add(uint256 x, uint256 y) external returns (uint256) envfree;
    function divide(uint256 x, uint256 y) external returns (uint256) envfree;
    function average(uint256 x, uint256 y) external returns (uint256) envfree;
    function flawedCeilDiv(uint256 n, uint256 d) external returns (uint256) envfree;
    function unsafeDivUp(uint256 x, uint256 y) external returns (uint256) envfree;
    function max(uint256 x, uint256 y) external returns (uint256) envfree;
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
    require(y == 0, "to prove that divide 0 should be revert");

    //action
    add@withrevert(x,y);
    bool addStatus = lastReverted;

    divide@withrevert(x,y);
    bool divideStatus = lastReverted;

    //assert
    assert addStatus == false;
    assert divideStatus == true;
}

rule check_average_is_returning_true(uint x, uint y){
    //action
    mathint result = average(x,y);

    //assert
    assert result == (x + y) / 2;
}

rule flawedCeilDiv_overflow() {
    uint256 n;
    uint256 d;

    require d != 0;
    
    mathint returnVal = flawedCeilDiv(n, d);
    mathint expectedVal = (n + d - 1) / d;

    assert returnVal == expectedVal;   
}

rule flawedCeilDiv_overflowIgnored() {
    uint256 n;
    uint256 d;

    require d != 0;
    mathint returnVal = flawedCeilDiv(n, d);

    uint256 numerator = require_uint256(n + d - 1);         
    uint256 expectedVal = require_uint256(numerator / d);  
                               
    assert returnVal == expectedVal;
}

rule unsafeDivUp_noOverflow() {
    uint256 n;
    uint256 d;

    require d != 0;
    mathint result = unsafeDivUp(n, d);        
    
    mathint expected = (n + d - 1) / d;
    assert result == expected;
}

rule check_add_revert_and_not_revert(uint x, uint y){
    uint z;
    
    // action
    if(x + y > max_uint256){
        //case revert because overflow
        z = add@withrevert(x,y);
        assert lastReverted;
    }else{
        // case not overflow
        z = add@withrevert(x,y);
        assert !lastReverted;
        assert x + y == z;
    }
}

rule check_add_revert_and_not_revert_with_mathint(uint x, uint y){
    mathint z = x + y;
    
    // action
    if(z > max_uint256){
        //case revert because overflow
        add@withrevert(x,y);
        assert lastReverted;
    }else{
        // case not overflow
        mathint result = add@withrevert(x,y);
        assert !lastReverted;
        assert result == z;
    }
}

rule check_returned_max_is_right(uint x, uint y){
    mathint expectedResult;
    
    if(x >= y){
        expectedResult = x;
    }else{
        expectedResult = y;
    }

    mathint realizeResult = max@withrevert(x,y);
    assert !lastReverted;
    assert realizeResult == expectedResult;
}


rule mulDivUp_roundOrRevert() {
    uint256 x;
    uint256 y;
    uint256 denominator;

    if (denominator == 0) { // catches revert condition: if denominator is zero 
        mulDivUp@withrevert(x, y, denominator); 
        assert lastReverted;
    }
    else if (x * y > max_uint256) { // catches revert condition: multiplication overflows a max_uint256 value
        mulDivUp@withrevert(x, y, denominator);
        assert lastReverted;
    } 
    else { // catches all non-revert conditions
        if (x * y % denominator == 0) { // if there's no remainder after x * y and denominator division
            mathint result = mulDivUp@withrevert(x, y, denominator);
            
            assert !lastReverted;
            assert result == x * y / denominator;
        } 
        else { // if there's a remainder after x * y and denominator division
            mathint result = mulDivUp@withrevert(x, y, denominator); 
            
            assert !lastReverted;
            assert result == (x * y / denominator) + 1;
        }
    }
}

rule mulDivUp_roundOrRevert_optimized() {
    uint256 x;
    uint256 y;
    uint256 denominator;

    mathint result = mulDivUp@withrevert(x, y, denominator);

    if (denominator == 0 || x * y > max_uint256) {
        assert lastReverted;
    } 
    else {
        if (x * y % denominator == 0) {
            assert !lastReverted;
            assert result == x * y / denominator;
        } 
        else {
            assert !lastReverted;
            assert result == (x * y / denominator) + 1;
        }
    }
}