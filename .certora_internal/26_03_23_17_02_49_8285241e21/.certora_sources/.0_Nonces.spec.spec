methods{
    function nonces(address owner) external returns (uint256) envfree;
    function _useNonce(address owner) external returns (uint256) envfree;
    function _useCheckedNonce(address owner, uint256 nonce) external envfree;
}

rule check_nonce_only_increments(method f, env e, calldataarg args)filtered {f -> !f.isView} {
    //precon
    address owner;
    mathint nonceCounterBefore = nonces(owner);

    //action
    f(e, args);

    //postcon
    mathint nonceCounterAfter = nonces(owner);

    //assert
    assert (nonceCounterBefore > nonceCounterAfter , "Nonce should only increment");
    assert (!lastReverted, "Increment Nonce should not reverted");
}
// rule check_increment_nonce_never_fails(method f, env e, calldataarg args){

// }
// rule check_increment_nonce_no_effect_on_other_nonces(method f, env e, calldataarg args){}


// The nonce only increments
// Incrementing a nonce never fails
// Incrementing one nonce has no effect on other nonces