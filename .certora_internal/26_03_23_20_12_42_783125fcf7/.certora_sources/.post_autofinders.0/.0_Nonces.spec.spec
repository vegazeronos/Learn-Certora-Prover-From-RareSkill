methods{
    function nonces(address owner) external returns (uint256) envfree;
    function _useNonce(address owner) external returns (uint256) envfree;
    function _useCheckedNonce(address owner, uint256 nonce) external envfree;
}

//helper --> just knew we can do shit like this
function check_sanity(address owner) returns bool{
    return nonces(owner) < max_uint256;
}
function check_sanity_address(address owner, address other) returns bool{
    return owner != other;
}


//rule

rule check_nonce_only_increments(method f, env e, calldataarg args, address owner)filtered {f -> !f.isView} {
    //precon
    require check_sanity(owner);
    mathint nonceCounterBefore = nonces(owner);

    //action
    f(e, args);

    //postcon
    mathint nonceCounterAfter = nonces(owner);

    //assert
    assert (nonceCounterBefore == nonceCounterAfter || nonceCounterBefore + 1 == nonceCounterAfter, "Nonce should only increment");
}

rule check_increment_use_nonce_never_fails(method f, env e, calldataarg args){
    //precon
    address owner;
    address other;
    require check_sanity(owner);
    require check_sanity_address(owner, other);
    mathint nonceCounterBefore = nonces(owner);
    mathint nonceCounterOtherBefore = nonces(other);

    //action
    // _useCheckedNonce@withrevert(owner, assert_uint256(nonceCounterBefore));
    // bool useCheckNonceRevert = lastReverted;
    _useNonce@withrevert(owner);
    bool useNonceRevert = lastReverted;


    //postcon
    mathint nonceCounterAfter = nonces(owner);
    mathint nonceCounterOtherAfter = nonces(other);


    //assert
    assert (!useNonceRevert => nonceCounterBefore == nonceCounterAfter || nonceCounterAfter == nonceCounterBefore + 1, "increment should never failed");
    assert (nonceCounterOtherBefore == nonceCounterOtherAfter, "Other nonces should not influenced");
}

rule check_increment_use_check_nonce_never_fails(method f, env e, calldataarg args){
    //precon
    address owner;
    address other;
    require check_sanity(owner);
    require check_sanity_address(owner, other);
    mathint nonceCounterBefore = nonces(owner);
    mathint nonceCounterOtherBefore = nonces(other);

    //action
    _useCheckedNonce@withrevert(owner, assert_uint256(nonceCounterBefore));
    bool useCheckNonceRevert = lastReverted;
    // _useNonce@withrevert(owner);
    // bool useNonceRevert = lastReverted;


    //postcon
    mathint nonceCounterAfter = nonces(owner);
    mathint nonceCounterOtherAfter = nonces(other);


    //assert
    assert (!useCheckNonceRevert => nonceCounterBefore == nonceCounterAfter || nonceCounterAfter == nonceCounterBefore + 1, "increment should never failed");
    assert (nonceCounterOtherBefore == nonceCounterOtherAfter, "Other nonces should not influenced");
}



// The nonce only increments 
// Incrementing a nonce never fails
// Incrementing one nonce has no effect on other nonces