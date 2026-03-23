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

rule check_anyone_call_increment_will_revert(env e){
    address current = owner();

    increment@withrevert(e);
    assert e.msg.sender == current => !lastReverted, "Only Owner can call increment";
    // while this, if owner --> not revert, everything that make revert will called violation
}

rule increment_notOwnerCannotCallIncrement(env e) {
    address current = owner();

    increment@withrevert(e);
    assert e.msg.sender != current => lastReverted, "access control failed";
}
// so the assert from last rule will say if not owner do the transaction, it will revert