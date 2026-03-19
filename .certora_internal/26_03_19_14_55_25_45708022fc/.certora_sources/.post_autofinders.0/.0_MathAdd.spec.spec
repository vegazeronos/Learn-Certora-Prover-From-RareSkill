methods {
    function add(uint256 x, uint256 y) external returns (uint256) envfree;
}

rule check_add_should_return_true(uint x, uint y){
    //action
    uint256 z = add@withrevert(x, y);

    //assert
    assert(z == x + y);
}