    // parametic rule is like fuzzing, that we command certora to call every possible external and public function in the contract to prove the assert
methods{
    function totalSupply() external returns(uint256) envfree;

}

rule parametic_rule_test_check(){
    env e;
    method f;
    calldataarg args;

    //action
    f(e, args);

    //assert
    satisfy true;
}

rule check_total_supply_is_constant(method f, env e, calldataarg args){
    //precon
    mathint totalSupplyBefore = totalSupply();

    //action
    f(e,args);

    //post con
    mathint totalSupplyAfter = totalSupply();

    //assert
    assert totalSupplyBefore == totalSupplyAfter;
}