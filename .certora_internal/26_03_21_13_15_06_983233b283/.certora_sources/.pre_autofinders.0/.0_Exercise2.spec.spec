methods{
    function min(uint256 x, uint256 y) external returns (uint256) envfree;
    function zeroFloorSub(uint256 x, uint256 y) external returns (uint256) envfree;
}

// prove that if x < y than result must be x, and vice versa
// prove that zeroFloorSub will return 0 if x < y
// prove that zeroFloorSub will return exact value if x - y

rule check_implication_min(uint256 x, uint256 y){
    assert x <= y => min(x,y) == x;
}

rule check_implication_min_reverse(uint256 x, uint256 y){
    assert min(x,y) == x => x <= y;
}

rule check_implication_zero_floor_sub_return_0(uint256 x, uint256 y){
    assert x < y => zeroFloorSub(x,y) == 0;
}
rule check_implication_zero_floor_sub_return_0_reverse(uint256 x, uint256 y){
    assert zeroFloorSub(x,y) == 0 => x <= y; // should be wrong / violated
}

rule check_implication_zero_floor_sub_return_rightamount(uint256 x, uint256 y){
    assert x > y => zeroFloorSub(x,y) == x - y;
}

rule check_implication_zero_floor_sub_return_rightamount_reverse(uint256 x, uint256 y){
    assert zeroFloorSub(x,y) == x - y => x >= y ;
}