// prove the 3 main function -> onlyOwner modifier, transferOwnership, renounceOwnership

methods{
    function owner() external returns(address) envfree;
    function triedCall() external;
}

definition nonpayable(env e) returns bool = e.msg.value == 0;

//TODO: triedCall can only be called by owner , success
//TODO: transferOwnership can only be called by owner and the owner now is the transfered address
//TODO: renounceOwnership can only be called by owner and the owner now is address 0

rule check_modifier_onlyOwner_can_only_be_called_by_owner(env e){
    //precon
    require nonpayable(e);
    address owner = owner();

    //action
    triedCall@withrevert(e);
    bool success = !lastReverted;

    //postcon
    //assert
    assert (success <=> e.msg.sender == owner, "only owner can call this");
}

rule check_transferOwnership_really_transfer_to_other(env e, address to){
    //precon
    require nonpayable(e);
    address ownerBefore = owner();

    //action
    transferOwnership@withrevert(e, to);
    bool success = !lastReverted;

    //postcon
    address ownerAfter = owner();
    
    //assert
    assert (success => ownerAfter == to , "success transfer ownership");
    assert (success <=> ownerBefore == e.msg.sender && to != 0, "the one call must be the owner");
}

rule check_renounceOwnership_really_go_to_zero_address(env e){
    //precon
    require nonpayable(e);
    address ownerBefore = owner();
    //action
    renounceOwnership@withrevert(e);
    bool success = !lastReverted;
    //postcon
    address ownerAfter = owner();
    //assert
    assert (success => ownerAfter == 0, "success renounce ownership");
    assert (success <=> e.msg.sender == ownerBefore, "success renounce ownership");
}

rule check_with_parametic_rules(env e, method f, calldataarg args){
    //precon
    require nonpayable(e);
    address ownerBefore = owner();

    //action
    f(e,args);

    //postcon
    address ownerAfter = owner();

    //assert
    assert (
        (f.selector == sig:transferOwnership(address).selector && ownerBefore != ownerAfter && ownerAfter != 0) ||
        (f.selector == sig:renounceOwnership().selector && ownerBefore != ownerAfter && ownerAfter == 0),
        "theres something wong, adam wong"
    );
}