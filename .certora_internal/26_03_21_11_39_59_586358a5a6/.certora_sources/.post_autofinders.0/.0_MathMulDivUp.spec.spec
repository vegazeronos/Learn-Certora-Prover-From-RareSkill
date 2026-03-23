methods{
    function mulDivUp(
        uint256 x,
        uint256 y,
        uint256 denominator
    ) external returns (uint256) envfree;
}

//TODO: rule 1 - 4
//1. revert if denominator == 0
//2. revert if x > uint256max / y  ==> prevent overflow x and y, therefore x < uint256 / y
//3. if x * y % denom > 1 ==> return result + 1
//4. if x* y % denom == 0 ==> return result

rule check_revert_if_denominator_zero(uint256 x, uint256 y, uint256 denominator){
    //precon
    require(denominator == 0, "to test it will revert");
    //action
    mulDivUp@withrevert(x,y,denominator);
    //post
    //assert
    assert lastReverted;
}
rule check_revert_if_x_more_than_maxuint_divide_by_y(uint256 x, uint256 y, uint256 denominator){
    //precon
    require(x > max_uint256 / y, "to test it will revert");
    //action
    mulDivUp@withrevert(x,y,denominator);
    //post
    //assert
    assert lastReverted;
}
rule check_result_must_add_one(uint256 x, uint256 y, uint256 denominator){
    //precon
    require((x * y % denominator) > 0, "to prove it will add one");
    require(denominator != 0, "to prevent revert");
    require(x < (max_uint256 / y), "to prevent revert");

    mathint expectedResult = ((x * y) / denominator) + 1;

    //action
    mathint realizeResult = mulDivUp(x,y,denominator);

    //post
    //assert
    assert realizeResult == expectedResult;
}
rule check_result_return_as_it_is(uint256 x, uint256 y, uint256 denominator){
    //precon
    require((x * y % denominator) == 0, "to prove it will add one");
    require(denominator != 0, "to prevent revert");
    require(x < (max_uint256 / y), "to prevent revert");

    mathint expectedResult = ((x * y) / denominator);

    //action
    mathint realizeResult = mulDivUp(x,y,denominator);

    //post
    //assert
    assert realizeResult == expectedResult;
}

rule check_all_of_above_on_one_rule(uint256 x, uint256 y, uint256 denominator){
    //precon   
    //action
    //post
    //assert
    // i think this quite impossible because we need to prove each rule is good
    satisfy true;
}