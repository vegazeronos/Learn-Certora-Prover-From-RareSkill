methods{
    function counter() external returns uint256 envfree;
    function owner() external returns address envfree;
    function increment() external;
}

rule check_increment_only_owner_can_call(env e){
    address current = owner();

    require e.msg.value == 0;
    require counter() < max_uint256;

    increment@withrevert(e);
    assert !lastReverted <=> e.msg.sender == current, "Access Control Failed";
}